#include <algorithm>
#include <iostream>
#include <ranges>
#include <unordered_map>
#include <vector>

using namespace std;

int main()
{
    unordered_map< int, int > counts{};

    int num = 0;
    while ( cin >> num )
    {
        if ( ! counts.contains( num ) )
        {
            counts[ num ] = 0;
        }
        counts[ num ]++;
    }

    auto          kv = views::keys( counts );
    vector< int > elements( kv.begin(), kv.end() );

    ranges::sort( elements,
                  [ &counts ]( int a, int b )
                  {
                      return counts[ a ] < counts[ b ];
                  } );

    int min_prod = 1;
    int max_prod = 1;

    for ( int i = 0; i < 3; i++ )
    {
        min_prod *= elements[ i ];
        max_prod *= elements[ elements.size() - i - 1 ];
    }

    cout << "Part 1: " << max_prod << endl;
    cout << "Part 2: " << min_prod << endl;

    return 0;
}